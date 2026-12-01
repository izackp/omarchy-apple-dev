//
//  C+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "C+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface C (CoreDataProperties)

+ (NSFetchRequest<C *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) A *a;
@property (nullable, nonatomic, retain) NSSet<B *> *b;

@end

@interface C (CoreDataGeneratedAccessors)

- (void)addBObject:(B *)value;
- (void)removeBObject:(B *)value;
- (void)addB:(NSSet<B *> *)values;
- (void)removeB:(NSSet<B *> *)values;

@end

NS_ASSUME_NONNULL_END
