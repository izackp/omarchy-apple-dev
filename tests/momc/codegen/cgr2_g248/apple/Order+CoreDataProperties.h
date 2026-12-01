//
//  Order+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Order.h"


NS_ASSUME_NONNULL_BEGIN

@interface Order (CoreDataProperties)

+ (NSFetchRequest<Order *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) float count;
@property (nullable, nonatomic, copy) NSDecimalNumber *value22;
@property (nonatomic) int64_t alpha8;
@property (nullable, nonatomic, copy) NSDecimalNumber *date;
@property (nullable, nonatomic, retain) NSSet<Order *> *tags;
@property (nullable, nonatomic, retain) NSManagedObject *a;

@end

@interface Order (CoreDataGeneratedAccessors)

- (void)addTagsObject:(Order *)value;
- (void)removeTagsObject:(Order *)value;
- (void)addTags:(NSSet<Order *> *)values;
- (void)removeTags:(NSSet<Order *> *)values;

@end

NS_ASSUME_NONNULL_END
