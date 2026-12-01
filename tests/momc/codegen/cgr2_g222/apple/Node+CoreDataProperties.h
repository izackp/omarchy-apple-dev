//
//  Node+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Other.Node.h"


NS_ASSUME_NONNULL_BEGIN

@interface Node (CoreDataProperties)

+ (NSFetchRequest<Node *> *)fetchRequest;

@property (nullable, nonatomic, retain) NSSet<Photo *> *tags;

@end

@interface Node (CoreDataGeneratedAccessors)

- (void)addTagsObject:(Photo *)value;
- (void)removeTagsObject:(Photo *)value;
- (void)addTags:(NSSet<Photo *> *)values;
- (void)removeTags:(NSSet<Photo *> *)values;

@end

NS_ASSUME_NONNULL_END
