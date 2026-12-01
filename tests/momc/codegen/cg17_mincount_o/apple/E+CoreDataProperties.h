//
//  E+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "E+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface E (CoreDataProperties)

+ (NSFetchRequest<E *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) NSSet<E *> *r;

@end

@interface E (CoreDataGeneratedAccessors)

- (void)addRObject:(E *)value;
- (void)removeRObject:(E *)value;
- (void)addR:(NSSet<E *> *)values;
- (void)removeR:(NSSet<E *> *)values;

@end

NS_ASSUME_NONNULL_END
