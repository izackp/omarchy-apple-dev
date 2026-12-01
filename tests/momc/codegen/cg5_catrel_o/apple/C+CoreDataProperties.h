//
//  C+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "C.h"


NS_ASSUME_NONNULL_BEGIN

@interface C (CoreDataProperties)

+ (NSFetchRequest<C *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) Bar *t;
@property (nullable, nonatomic, retain) D *r;
@property (nullable, nonatomic, retain) NSSet<D *> *m;
@property (nullable, nonatomic, retain) C *s;

@end

@interface C (CoreDataGeneratedAccessors)

- (void)addMObject:(D *)value;
- (void)removeMObject:(D *)value;
- (void)addM:(NSSet<D *> *)values;
- (void)removeM:(NSSet<D *> *)values;

@end

NS_ASSUME_NONNULL_END
