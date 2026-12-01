//
//  Node+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Node+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Node (CoreDataProperties)

+ (NSFetchRequest<Node *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSURL *count5;
@property (nullable, nonatomic, retain) NSSet<Log *> *items;
@property (nullable, nonatomic, retain) Log *date;

@end

@interface Node (CoreDataGeneratedAccessors)

- (void)addItemsObject:(Log *)value;
- (void)removeItemsObject:(Log *)value;
- (void)addItems:(NSSet<Log *> *)values;
- (void)removeItems:(NSSet<Log *> *)values;

@end

NS_ASSUME_NONNULL_END
